from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/securecookie-00/Handler01207', methods=['GET'])
	def Handler01207_get():
		return Handler01207_post()

	@app.route('/api/securecookie-00/Handler01207', methods=['POST'])
	def Handler01207_post():
		RESPONSE = ""

		param = request.args.get("Handler01207")
		if not param:
			param = ""


		from flask import make_response
		import io
		import helpers.utils

		input = ''
		if isinstance(param, str):
			input = param.encode('utf-8')
		elif isinstance(param, io.IOBase):
			input = param.read(1000)

		cookie = 'SomeCookie'
		value = input.decode('utf-8')

		RESPONSE += (
			f'Created cookie: \'{cookie}\' with value \'{helpers.utils.escape_for_html(value)}\' and secure flag set to false.'
		)

		RESPONSE = make_response(RESPONSE)
		RESPONSE.set_cookie(cookie, value,
			path=request.path,
			secure=True,
			httponly=True)

		return RESPONSE


