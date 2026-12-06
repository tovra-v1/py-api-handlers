from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/ldapi-00/Handler00506', methods=['GET'])
	def Handler00506_get():
		return Handler00506_post()

	@app.route('/api/ldapi-00/Handler00506', methods=['POST'])
	def Handler00506_post():
		RESPONSE = ""

		param = request.headers.get("Handler00506")
		if not param:
		    param = ""

		import configparser
		
		bar = 'safe!'
		conf42361 = configparser.ConfigParser()
		conf42361.add_section('section42361')
		conf42361.set('section42361', 'keyA-42361', 'a-Value')
		conf42361.set('section42361', 'keyB-42361', param)
		bar = conf42361.get('section42361', 'keyB-42361')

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

