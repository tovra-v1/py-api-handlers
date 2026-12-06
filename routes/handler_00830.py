from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00830', methods=['GET'])
	def Handler00830_get():
		return Handler00830_post()

	@app.route('/api/xss-00/Handler00830', methods=['POST'])
	def Handler00830_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00830")
		if not param:
			param = ""

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

