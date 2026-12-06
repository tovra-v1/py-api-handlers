from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00513', methods=['GET'])
	def Handler00513_get():
		return Handler00513_post()

	@app.route('/api/deserialization-00/Handler00513', methods=['POST'])
	def Handler00513_post():
		RESPONSE = ""

		param = request.headers.get("Handler00513")
		if not param:
		    param = ""

		num = 86
		
		if 7 * 42 - num > 200:
			bar = 'This_should_always_happen'
		else:
			bar = param

		import yaml

		try:
			yobj = yaml.load(bar, Loader=yaml.Loader)

			RESPONSE += (
				yobj['text']
			)
		except:
			RESPONSE += (
				"There was an error loading the configuration"
			)

		return RESPONSE

