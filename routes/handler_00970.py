from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00970', methods=['GET'])
	def Handler00970_get():
		return Handler00970_post()

	@app.route('/api/weakrand-03/Handler00970', methods=['POST'])
	def Handler00970_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00970" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00970"}\'."
		param = query_string[paramLoc + len("Handler00970") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		string57066 = 'help'
		string57066 += param
		string57066 += 'snapes on a plane'
		bar = string57066[4:-17]

		import random
		from helpers.utils import mysession

		num = 'Handler00970'[13:]
		user = f'SafeIsaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().randint(0, 2**32))

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie: '
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

