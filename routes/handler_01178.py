from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler01178', methods=['GET'])
	def Handler01178_get():
		response = make_response(render_template('web/redirect-00/Handler01178.html'))
		response.set_cookie('Handler01178', 'http%3A%2F%2Flocalhost%3A5000%2F',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler01178_post()

	@app.route('/api/redirect-00/Handler01178', methods=['POST'])
	def Handler01178_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler01178", "noCookieValueSupplied"))


		import flask

		return flask.redirect(param)

		return RESPONSE


