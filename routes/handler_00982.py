from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00982', methods=['GET'])
	def Handler00982_get():
		return Handler00982_post()

	@app.route('/api/redirect-00/Handler00982', methods=['POST'])
	def Handler00982_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00982" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00982"}\'."
		param = query_string[paramLoc + len("Handler00982") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		bar = param

		import flask

		return flask.redirect(bar)

		return RESPONSE

