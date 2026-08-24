import frappe


def execute():
	"""Remove Account Restriction Item child rows that should never be there.

	Cleans three cases left over on installed sites:
	1. Blank account rows (account is NULL or empty) that poison the IN subquery.
	2. Orphan rows with an empty/NULL parent link.
	3. Orphan rows whose parent no longer points at an existing Account
	   Restriction document (deleted parent), so they are invisible in the form
	   but still evaluated by the permission conditions.
	"""
	# Blank account rows.
	frappe.db.sql("delete from `tabAccount Restriction Item` where ifnull(account,'')=''")

	# Rows with no parent link at all.
	frappe.db.sql("delete from `tabAccount Restriction Item` where ifnull(parent,'')=''")

	# Rows whose Account Restriction parent no longer exists.
	frappe.db.sql(
		"""
		delete ari from `tabAccount Restriction Item` ari
		where ari.parenttype = 'Account Restriction'
			and not exists (
				select 1 from `tabAccount Restriction` ar
				where ar.name = ari.parent
			)
		"""
	)
