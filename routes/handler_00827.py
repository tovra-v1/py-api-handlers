from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00827', methods=['GET'])
	def Handler00827_get():
		return Handler00827_post()

	@app.route('/api/deserialization-00/Handler00827', methods=['POST'])
	def Handler00827_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00827")
		param = ""
		if values:
			param = values[0]

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param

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

