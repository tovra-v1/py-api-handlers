from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00608', methods=['GET'])
	def Handler00608_get():
		return Handler00608_post()

	@app.route('/api/deserialization-00/Handler00608', methods=['POST'])
	def Handler00608_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00608")
		
		if headers:
			param = headers[0]

		possible = "ABC"
		guess = possible[1]
		
		match guess:
			case 'A':
				bar = param
			case 'B':
				bar = 'bob'
			case 'C' | 'D':
				bar = param
			case _:
				bar = 'bob\'s your uncle'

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

