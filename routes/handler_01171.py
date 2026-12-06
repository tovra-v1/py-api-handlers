from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/ldapi-00/Handler01171', methods=['GET'])
	def Handler01171_get():
		return Handler01171_post()

	@app.route('/api/ldapi-00/Handler01171', methods=['POST'])
	def Handler01171_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01171")

		import configparser
		
		bar = 'safe!'
		conf83607 = configparser.ConfigParser()
		conf83607.add_section('section83607')
		conf83607.set('section83607', 'keyA-83607', 'a-Value')
		conf83607.set('section83607', 'keyB-83607', param)
		bar = conf83607.get('section83607', 'keyB-83607')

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

