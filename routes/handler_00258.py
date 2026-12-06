from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00258', methods=['GET'])
	def Handler00258_get():
		return Handler00258_post()

	@app.route('/api/redirect-00/Handler00258', methods=['POST'])
	def Handler00258_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00258")
		param = ""
		if values:
			param = values[0]

		bar = param

		import flask

		return flask.redirect(bar)

		return RESPONSE

