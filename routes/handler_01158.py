from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler01158', methods=['GET'])
	def Handler01158_get():
		return Handler01158_post()

	@app.route('/api/redirect-00/Handler01158', methods=['POST'])
	def Handler01158_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01158")

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

		import flask

		return flask.redirect(bar)

		return RESPONSE

