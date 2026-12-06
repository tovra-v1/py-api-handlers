from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/securecookie-00/Handler00718', methods=['GET'])
	def Handler00718_get():
		return Handler00718_post()

	@app.route('/api/securecookie-00/Handler00718', methods=['POST'])
	def Handler00718_post():
		RESPONSE = ""

		param = request.args.get("Handler00718")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf89699 = configparser.ConfigParser()
		conf89699.add_section('section89699')
		conf89699.set('section89699', 'keyA-89699', 'a-Value')
		conf89699.set('section89699', 'keyB-89699', param)
		bar = conf89699.get('section89699', 'keyB-89699')

		from flask import make_response
		import io
		import helpers.utils

		input = ''
		if isinstance(bar, str):
			input = bar.encode('utf-8')
		elif isinstance(bar, io.IOBase):
			input = bar.read(1000)

		cookie = 'SomeCookie'
		value = input.decode('utf-8')

		RESPONSE += (
			f'Created cookie: \'{cookie}\' with value \'{helpers.utils.escape_for_html(value)}\' and secure flag set to false.'
		)

		RESPONSE = make_response(RESPONSE)
		RESPONSE.set_cookie(cookie, value,
			path=request.path,
			secure=False,
			httponly=True)

		return RESPONSE

