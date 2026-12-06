from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/ldapi-00/Handler00430', methods=['GET'])
	def Handler00430_get():
		return Handler00430_post()

	@app.route('/api/ldapi-00/Handler00430', methods=['POST'])
	def Handler00430_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00430" in request.form.getlist(name):
				param = name
				break

		string56477 = 'help'
		string56477 += param
		string56477 += 'snapes on a plane'
		bar = string56477[4:-17]

		import helpers.ldap
		import ldap3

		base = 'ou=users,ou=system'
		filter = f'(&(objectclass=person)(uid={bar}))'
		try:
			conn = helpers.ldap.get_connection()
			conn.search(base, filter, attributes=ldap3.ALL_ATTRIBUTES)
			found = False
			for e in conn.entries:
				RESPONSE += (
					f'LDAP query results:<br>'
					f'Record found with name {e['uid']}<br>'
					f'Address: {e['street']}<br>'
				)
				found = True
			conn.unbind()

			if not found:
				RESPONSE += (
					f'LDAP query results: nothing found for query: {helpers.utils.escape_for_html(filter)}'
				)
		except IOError:
			RESPONSE += (
				"Error processing LDAP query."
			)

		return RESPONSE

