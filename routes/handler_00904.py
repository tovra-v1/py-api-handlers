from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00904', methods=['GET'])
	def Handler00904_get():
		return Handler00904_post()

	@app.route('/api/deserialization-00/Handler00904', methods=['POST'])
	def Handler00904_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00904")
		if not param:
			param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]

		import yaml

		try:
			yobj = yaml.safe_load(bar)

			RESPONSE += (
				yobj['text']
			)
		except:
			RESPONSE += (
				"There was an error loading the configuration"
			)

		return RESPONSE

