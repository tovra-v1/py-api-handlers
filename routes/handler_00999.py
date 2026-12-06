from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00999', methods=['GET'])
	def Handler00999_get():
		return Handler00999_post()

	@app.route('/api/deserialization-00/Handler00999', methods=['POST'])
	def Handler00999_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00999" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00999"}\'."
		param = query_string[paramLoc + len("Handler00999") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		string83950 = ''
		data12 = ''
		copy = string83950
		string83950 = ''
		string83950 += param
		copy += 'SomeOKString'
		bar = copy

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

