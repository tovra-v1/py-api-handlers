from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00278', methods=['GET'])
	def Handler00278_get():
		return Handler00278_post()

	@app.route('/api/xss-00/Handler00278', methods=['POST'])
	def Handler00278_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00278")
		if not param:
			param = ""

		bar = param + '_SafeStuff'


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

