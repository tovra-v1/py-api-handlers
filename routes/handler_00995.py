from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00995', methods=['GET'])
	def Handler00995_get():
		return Handler00995_post()

	@app.route('/api/deserialization-00/Handler00995', methods=['POST'])
	def Handler00995_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00995" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00995"}\'."
		param = query_string[paramLoc + len("Handler00995") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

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

