from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00905', methods=['GET'])
	def Handler00905_get():
		return Handler00905_post()

	@app.route('/api/xss-00/Handler00905', methods=['POST'])
	def Handler00905_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00905" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00905"}\'."
		param = query_string[paramLoc + len("Handler00905") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map90522 = {}
		map90522['keyA-90522'] = 'a-Value'
		map90522['keyB-90522'] = param
		map90522['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map90522['keyB-90522']
		bar = map90522['keyA-90522']


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

