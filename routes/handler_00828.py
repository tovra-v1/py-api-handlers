from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00828', methods=['GET'])
	def Handler00828_get():
		return Handler00828_post()

	@app.route('/api/deserialization-00/Handler00828', methods=['POST'])
	def Handler00828_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00828")
		param = ""
		if values:
			param = values[0]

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

