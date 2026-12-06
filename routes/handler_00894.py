from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00894', methods=['GET'])
	def Handler00894_get():
		return Handler00894_post()

	@app.route('/api/codeinj-00/Handler00894', methods=['POST'])
	def Handler00894_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00894")
		if not param:
			param = ""

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

