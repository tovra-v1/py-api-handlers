from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00951', methods=['GET'])
	def Handler00951_get():
		return Handler00951_post()

	@app.route('/api/weakrand-03/Handler00951', methods=['POST'])
	def Handler00951_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00951" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00951"}\'."
		param = query_string[paramLoc + len("Handler00951") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		bar = ''
		if param:
			bar = param.split(' ')[0]

		import random
		from helpers.utils import mysession

		num = 'Handler00951'[13:]
		user = f'Randall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.random())[2:]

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

