from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler01099', methods=['GET'])
	def Handler01099_get():
		return Handler01099_post()

	@app.route('/api/deserialization-00/Handler01099', methods=['POST'])
	def Handler01099_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		string28092 = ''
		data12 = ''
		copy = string28092
		string28092 = ''
		string28092 += param
		copy += 'SomeOKString'
		bar = copy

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

