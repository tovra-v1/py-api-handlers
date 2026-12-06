from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/securecookie-00/Handler00494', methods=['GET'])
	def Handler00494_get():
		return Handler00494_post()

	@app.route('/api/securecookie-00/Handler00494', methods=['POST'])
	def Handler00494_post():
		RESPONSE = ""

		param = request.headers.get("Handler00494")
		if not param:
		    param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]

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

