from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00884', methods=['GET'])
	def Handler00884_get():
		return Handler00884_post()

	@app.route('/api/xss-00/Handler00884', methods=['POST'])
	def Handler00884_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00884")
		if not param:
			param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler00884': bar}))
		

		return RESPONSE

