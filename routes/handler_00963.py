from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00963', methods=['GET'])
	def Handler00963_get():
		return Handler00963_post()

	@app.route('/api/weakrand-03/Handler00963', methods=['POST'])
	def Handler00963_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00963" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00963"}\'."
		param = query_string[paramLoc + len("Handler00963") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map83104 = {}
		map83104['keyA-83104'] = 'a-Value'
		map83104['keyB-83104'] = param
		map83104['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map83104['keyB-83104']
		bar = map83104['keyA-83104']

		import random
		from helpers.utils import mysession

		num = 'Handler00963'[13:]
		user = f'SafeRandy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().getrandbits(32))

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

