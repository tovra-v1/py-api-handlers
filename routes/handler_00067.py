from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00067', methods=['GET'])
	def Handler00067_get():
		response = make_response(render_template('web/redirect-00/Handler00067.html'))
		response.set_cookie('Handler00067', 'http%3A%2F%2Flocalhost%3A5000%2F',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00067_post()

	@app.route('/api/redirect-00/Handler00067', methods=['POST'])
	def Handler00067_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00067", "noCookieValueSupplied"))

		import base64
		tmp = base64.b64encode(param.encode('utf-8'))
		bar = base64.b64decode(tmp).decode('utf-8')

		import flask

		return flask.redirect(bar)

		return RESPONSE

