from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/ldapi-00/Handler00990', methods=['GET'])
	def Handler00990_get():
		return Handler00990_post()

	@app.route('/api/ldapi-00/Handler00990', methods=['POST'])
	def Handler00990_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00990" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00990"}\'."
		param = query_string[paramLoc + len("Handler00990") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		import configparser
		
		bar = 'safe!'
		conf89642 = configparser.ConfigParser()
		conf89642.add_section('section89642')
		conf89642.set('section89642', 'keyA-89642', 'a_Value')
		conf89642.set('section89642', 'keyB-89642', param)
		bar = conf89642.get('section89642', 'keyA-89642')

		import helpers.ldap
		import ldap3

		base = 'ou=users,ou=system'
		filter = f'(&(objectclass=person)(|(uid={bar})(street=The streetz 4 Ms bar)))'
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
		except:
			RESPONSE += (
				"Error processing LDAP query."
			)

		return RESPONSE

