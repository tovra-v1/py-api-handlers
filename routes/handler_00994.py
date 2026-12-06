from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00994', methods=['GET'])
	def Handler00994_get():
		return Handler00994_post()

	@app.route('/api/deserialization-00/Handler00994', methods=['POST'])
	def Handler00994_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00994" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00994"}\'."
		param = query_string[paramLoc + len("Handler00994") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map95803 = {}
		map95803['keyA-95803'] = 'a-Value'
		map95803['keyB-95803'] = param
		map95803['keyC'] = 'another-Value'
		bar = map95803['keyB-95803']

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

