from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/securecookie-00/Handler00719', methods=['GET'])
	def Handler00719_get():
		return Handler00719_post()

	@app.route('/api/securecookie-00/Handler00719', methods=['POST'])
	def Handler00719_post():
		RESPONSE = ""

		param = request.args.get("Handler00719")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf49960 = configparser.ConfigParser()
		conf49960.add_section('section49960')
		conf49960.set('section49960', 'keyA-49960', 'a_Value')
		conf49960.set('section49960', 'keyB-49960', param)
		bar = conf49960.get('section49960', 'keyA-49960')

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

