from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00270', methods=['GET'])
	def Handler00270_get():
		return Handler00270_post()

	@app.route('/api/deserialization-00/Handler00270', methods=['POST'])
	def Handler00270_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00270")
		param = ""
		if values:
			param = values[0]

		bar = param + '_SafeStuff'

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

