from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00495', methods=['GET'])
	def Handler00495_get():
		return Handler00495_post()

	@app.route('/api/redirect-00/Handler00495', methods=['POST'])
	def Handler00495_post():
		RESPONSE = ""

		param = request.headers.get("Handler00495")
		if not param:
		    param = ""

		import base64
		tmp = base64.b64encode(param.encode('utf-8'))
		bar = base64.b64decode(tmp).decode('utf-8')

		import flask

		return flask.redirect(bar)

		return RESPONSE

