from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00068', methods=['GET'])
	def Handler00068_get():
		response = make_response(render_template('web/redirect-00/Handler00068.html'))
		response.set_cookie('Handler00068', 'http%3A%2F%2Flocalhost%3A5000%2F',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00068_post()

	@app.route('/api/redirect-00/Handler00068', methods=['POST'])
	def Handler00068_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00068", "noCookieValueSupplied"))

		map43804 = {}
		map43804['keyA-43804'] = 'a-Value'
		map43804['keyB-43804'] = param
		map43804['keyC'] = 'another-Value'
		bar = map43804['keyB-43804']

		import flask

		return flask.redirect(bar)

		return RESPONSE

