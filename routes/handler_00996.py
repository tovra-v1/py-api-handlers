from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00996', methods=['GET'])
	def Handler00996_get():
		return Handler00996_post()

	@app.route('/api/deserialization-00/Handler00996', methods=['POST'])
	def Handler00996_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00996" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00996"}\'."
		param = query_string[paramLoc + len("Handler00996") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map4033 = {}
		map4033['keyA-4033'] = 'a-Value'
		map4033['keyB-4033'] = param
		map4033['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map4033['keyB-4033']
		bar = map4033['keyA-4033']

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

