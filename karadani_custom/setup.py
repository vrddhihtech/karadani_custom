import frappe

# Standard print formats kept disabled so users only see Karadani formats.
# An upstream update can re-enable or add these; this runs after every migrate.
# Names that no longer exist are skipped.
DISABLE = [
    # erpnext v16.6x+
    "Sales Invoice Classic", "Sales Invoice Bordered", "Sales Invoice Modern", "Sales Invoice Modern with Images",
    "Quotation Classic", "Quotation Bordered", "Quotation Modern", "Quotation Modern with Images",
    "Sales Order Classic", "Sales Order Bordered", "Sales Order Modern", "Sales Order Modern with Images",
    "Purchase Order Classic", "Purchase Order Bordered", "Purchase Order Modern", "Purchase Order Modern with Images",
    # older erpnext names
    "Sales Invoice Standard", "Sales Invoice with Item Image", "Quotation Standard", "Quotation with Item Image",
    "Sales Invoice Return", "Sales Auditing Voucher",
    # india_compliance / regional
    "e-Invoice", "GST Tax Invoice", "Tax Invoice", "Detailed Tax Invoice", "Simplified Tax Invoice", "Purchase eInvoice",
]


def after_migrate():
    for name in DISABLE:
        if frappe.db.exists("Print Format", name) and not frappe.db.get_value("Print Format", name, "disabled"):
            frappe.db.set_value("Print Format", name, "disabled", 1, update_modified=False)
    ensure_print_settings()
    frappe.db.commit()


def ensure_print_settings():
    # Print button sends the server-generated PDF, so letter head header/footer and fonts match the PDF
    frappe.db.set_single_value("Print Settings", "print_generated_pdf", 1)
