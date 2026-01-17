from frappe.model.document import Document
import frappe
from frappe.utils import getdate, flt
from frappe.model.naming import make_autoname

class PartyStatement(Document):
    def before_submit(self):
        """Validate approval before submission"""
        if not self.customer_approved:
            frappe.throw("Document must be approved before submission")
    def __init__(self, *args, **kwargs):
        super(PartyStatement, self).__init__(*args, **kwargs)
        self.current_opening_entries = 0

    def before_insert(self):
        """Set naming series before the document is inserted"""
        self.set_naming_series()

    def validate(self):
        self.validate_dates()
        self.set_report_date()
            
    def validate_dates(self):
        if getdate(self.from_date) > getdate(self.to_date):
            frappe.throw("From Date cannot be greater than To Date")
            
    def set_report_date(self):
        self.report_date = frappe.utils.now_datetime().date()

    def set_naming_series(self):
        """Set the naming series based on party type"""
        if not self.party_type:
            return
            
        default_series = {
            "Customer": "CUST-STMT-.YYYY.-",
            "Supplier": "SUPP-STMT-.YYYY.-"
        }
        
        self.naming_series = default_series.get(self.party_type, "")

    def autoname(self):
        if not self.naming_series:
            self.set_naming_series()
        
        self.name = make_autoname(self.naming_series, doc=self)

    @frappe.whitelist()
    def fetch_entries(self):
        """Fetch all entries for the party within the date range"""
        self.current_opening_entries = 0  # Reset current period opening entries
        self.get_party_ledger_entries()
        self.calculate_totals()
        self.save()
        
    def get_party_ledger_entries(self):
        # Clear existing entries
        self.payment_entries = []
        self.invoices = []
        self.journal_entries = []
        
        # Get GL Entries
        filters = {
            "party_type": self.party_type,
            "party": self.party,
            "company": self.company,
            "posting_date": ["between", [self.from_date, self.to_date]],
            "is_cancelled": 0
        }
        
        if self.finance_book:
            filters["finance_book"] = self.finance_book
            
        gl_entries = frappe.get_all(
            "GL Entry",
            filters=filters,
            fields=["posting_date", "voucher_type", "voucher_no", "debit", 
                   "credit", "remarks", "against_voucher_type", "against_voucher"],
            order_by="posting_date"
        )
        
        # Process entries
        for entry in gl_entries:
            if entry.voucher_type == "Payment Entry":
                self.add_payment_entry(entry)
            elif entry.voucher_type in ["Sales Invoice", "Purchase Invoice"]:
                self.add_invoice_entry(entry)
            elif entry.voucher_type == "Journal Entry" and self.include_journal_entries:
                self.add_journal_entry(entry)

    def add_payment_entry(self, entry):
        pe = frappe.get_doc("Payment Entry", entry.voucher_no)
        self.append("payment_entries", {
            "date": entry.posting_date,
            "document_type": entry.voucher_type,
            "document_no": entry.voucher_no,
            "debit_amount": entry.debit,
            "credit_amount": entry.credit,
            "remarks": entry.remarks or pe.remarks,
            "against_document_type": entry.against_voucher_type,
            "against_document_no": entry.against_voucher
        })

    def add_invoice_entry(self, entry):
        inv = frappe.get_doc(entry.voucher_type, entry.voucher_no)
        
        # Check if this is an opening entry
        if inv.get('is_opening') == 'Yes':
            # Add to current period opening entries instead of listing in invoices
            self.current_opening_entries += (entry.debit - entry.credit)
            frappe.msgprint(f"Adding to current opening entries: {entry.voucher_no} - Amount: {entry.debit - entry.credit}")
            return
            
        self.append("invoices", {
            "date": entry.posting_date,
            "document_type": entry.voucher_type,
            "document_no": entry.voucher_no,
            "debit_amount": entry.debit,
            "credit_amount": entry.credit,
            "remarks": entry.remarks or inv.remarks,
            "due_date": inv.due_date,
            "bill_no": inv.bill_no if entry.voucher_type == "Purchase Invoice" else inv.name,
            "bill_date": inv.bill_date if entry.voucher_type == "Purchase Invoice" else inv.posting_date
        })

    def add_journal_entry(self, entry):
        je = frappe.get_doc("Journal Entry", entry.voucher_no)
        is_party_entry = any(
            acc.party_type == self.party_type and acc.party == self.party 
            for acc in je.accounts
        )
        
        if is_party_entry:
            self.append("journal_entries", {
                "date": entry.posting_date,
                "document_type": entry.voucher_type,
                "document_no": entry.voucher_no,
                "debit_amount": entry.debit,
                "credit_amount": entry.credit,
                "remarks": entry.remarks or je.remark,
                "journal_entry_type": je.voucher_type,
                "against_document_type": entry.against_voucher_type,
                "against_document_no": entry.against_voucher
            })
                
    def calculate_totals(self):
        # Calculate regular opening balance
        self.regular_opening_balance = flt(frappe.db.sql("""
            SELECT SUM(debit) - SUM(credit) as balance
            FROM `tabGL Entry`
            WHERE party_type = %s
            AND party = %s
            AND company = %s
            AND posting_date < %s
            AND is_cancelled = 0
            AND voucher_type NOT IN ('Sales Invoice', 'Purchase Invoice')
            {finance_book_condition}
        """.format(
            finance_book_condition=self.finance_book and "AND finance_book = %s" or ""
        ), 
        tuple(filter(None, [
            self.party_type, 
            self.party, 
            self.company, 
            self.from_date,
            self.finance_book
        ])), as_dict=1)[0].balance or 0)

        # Get opening invoice balance
        inv_type = "Sales Invoice" if self.party_type == "Customer" else "Purchase Invoice"
        
        # Calculate opening invoice balance
        self.opening_invoice_balance = flt(frappe.db.sql("""
            SELECT SUM(gle.debit - gle.credit) as balance
            FROM `tabGL Entry` gle
            INNER JOIN `tab{inv_type}` inv ON gle.voucher_no = inv.name
            WHERE gle.party_type = %(party_type)s
            AND gle.party = %(party)s
            AND gle.company = %(company)s
            AND gle.posting_date >= %(from_date)s
            AND gle.posting_date <= %(to_date)s
            AND gle.is_cancelled = 0
            AND inv.is_opening = 'Yes'
        """.format(inv_type=inv_type), {
            "party_type": self.party_type,
            "party": self.party,
            "company": self.company,
            "from_date": self.from_date,
            "to_date": self.to_date
        }, as_dict=1)[0].balance or 0)
        
        # Set total opening balance
        self.opening_balance = (
            flt(self.regular_opening_balance) + 
            flt(self.opening_invoice_balance)
        )
        
        # Calculate totals from all entry types
        all_entries = (
            list(self.payment_entries) + 
            list(self.invoices) + 
            (list(self.journal_entries) if self.include_journal_entries else [])
        )
        
        self.total_debit = sum(flt(entry.debit_amount) for entry in all_entries)
        self.total_credit = sum(flt(entry.credit_amount) for entry in all_entries)
        
        # Calculate closing balance
        self.closing_balance = flt(self.opening_balance) + flt(self.total_debit) - flt(self.total_credit)