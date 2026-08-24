# Copyright (c) 2022, Peniel Technology LLC and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document

class AccountRestriction(Document):
	def validate(self):
		self.restricted_accounts = [d for d in self.restricted_accounts if d.account]
