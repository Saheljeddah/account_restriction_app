import frappe


def get_restricted_accounts(user):
    """Return the list of accounts restricted for the user, ignoring blank rows."""
    accounts = frappe.get_all(
        "Account Restriction Item",
        filters={
            "parenttype": "Account Restriction",
            "parent": user,
            "enable": 1,
        },
        pluck="account",
    )

    return [account for account in accounts if account]


def get_escaped_account_list(user):
    """Return the restricted accounts as an escaped, comma separated SQL list."""
    accounts = get_restricted_accounts(user)

    if not accounts:
        return None

    return ", ".join(frappe.db.escape(account) for account in accounts)


def exclude_restricted_accounts_journal_entry(user=None):
    if not user:
        user = frappe.session.user

    if user == "Administrator":
        return ""

    account_list = get_escaped_account_list(user)

    if not account_list:
        return ""

    return """(`tabJournal Entry`.`name` not in (select `parent` from `tabJournal Entry Account` where `account` in ({})))""".format(account_list)


def exclude_restricted_accounts_gl_entry(user=None):
    if not user:
        user = frappe.session.user

    if user == "Administrator":
        return ""

    account_list = get_escaped_account_list(user)

    if not account_list:
        return ""

    return """(ifnull(`tabGL Entry`.`account`, '') not in ({}))""".format(account_list)


def exclude_restricted_accounts_accounts(user=None):
    if not user:
        user = frappe.session.user

    if user == "Administrator":
        return ""

    account_list = get_escaped_account_list(user)

    if not account_list:
        return ""

    return """(`tabAccount`.`name` not in ({}))""".format(account_list)


def account_has_permission(doc, user=None, permission_type=None):
    if not user:
        user = frappe.session.user

    if user == "Administrator":
        return True

    if not doc or not doc.name:
        return True

    return not frappe.db.exists(
        "Account Restriction Item",
        {
            "parenttype": "Account Restriction",
            "parent": user,
            "enable": 1,
            "account": doc.name,
        },
    )
