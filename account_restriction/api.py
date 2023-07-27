import frappe
import erpnext
from frappe import _

def exclude_restricted_accounts_journal_entry(user):
    if not user:
        user = frappe.session.user

    if user != 'Administrator':
        return """(name not in (select parent from `tabJournal Entry Account` where account in (select account from `tabAccount Restriction Item` where `parent` = '{}' and `enable` = 1)))""".format(user)
    
            
def exclude_restricted_accounts_gl_entry(user):
    if not user:
        user = frappe.session.user
    
    if user != 'Administrator':
        return """(account not in (select account from `tabAccount Restriction Item` where `parent` = '{}' and `enable` = 1) and against not in (select account from `tabAccount Restriction Item` where `parent` = '{}' and `enable` = 1))""".format(user, user)

def exclude_restricted_accounts_accounts(user):
    if not user:
        user = frappe.session.user

    return """(`name` NOT IN (SELECT tri.`account` FROM `tabAccount Restriction Item` tri WHERE tri.`parent` = {} AND tri.`enable` = 1))""".format(frappe.db.escape(user))

def account_has_permission(doc, user=None, permission_type=None):

    if not user:
        user = frappe.session.user

    restriction_exists = frappe.db.exists("Account Restriction Item", {
        "parent": user,
        "enable": 1,
        "account": doc.name,
    })

    if restriction_exists:
        return False

    return True