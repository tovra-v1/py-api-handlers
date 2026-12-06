from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00829', methods=['GET'])
	def Handler00829_get():
		return Handler00829_post()

	@app.route('/api/xss-00/Handler00829', methods=['POST'])
	def Handler00829_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00829")
		if not param:
			param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

