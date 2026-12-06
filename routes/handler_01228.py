from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler01228', methods=['GET'])
	def Handler01228_get():
		return Handler01228_post()

	@app.route('/api/deserialization-00/Handler01228', methods=['POST'])
	def Handler01228_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""


		import yaml

		try:
			yobj = yaml.safe_load(param)

			RESPONSE += (
				yobj['text']
			)
		except:
			RESPONSE += (
				"There was an error loading the configuration"
			)

		return RESPONSE


