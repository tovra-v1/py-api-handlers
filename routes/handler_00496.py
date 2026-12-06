from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00496', methods=['GET'])
	def Handler00496_get():
		return Handler00496_post()

	@app.route('/api/redirect-00/Handler00496', methods=['POST'])
	def Handler00496_post():
		RESPONSE = ""

		param = request.headers.get("Handler00496")
		if not param:
		    param = ""

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param

		import flask

		return flask.redirect(bar)

		return RESPONSE

