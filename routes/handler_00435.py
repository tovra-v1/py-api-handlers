from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00435', methods=['GET'])
	def Handler00435_get():
		return Handler00435_post()

	@app.route('/api/deserialization-00/Handler00435', methods=['POST'])
	def Handler00435_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00435" in request.form.getlist(name):
				param = name
				break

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

