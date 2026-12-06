from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00282', methods=['GET'])
	def Handler00282_get():
		return Handler00282_post()

	@app.route('/api/xss-00/Handler00282', methods=['POST'])
	def Handler00282_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00282")
		if not param:
			param = ""

		import html
		
		bar = html.escape(param)


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

