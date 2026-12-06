from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00259', methods=['GET'])
	def Handler00259_get():
		return Handler00259_post()

	@app.route('/api/redirect-00/Handler00259', methods=['POST'])
	def Handler00259_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00259")
		param = ""
		if values:
			param = values[0]

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

		import flask

		return flask.redirect(bar)

		return RESPONSE

