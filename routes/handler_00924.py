from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00924', methods=['GET'])
	def Handler00924_get():
		return Handler00924_post()

	@app.route('/api/xss-00/Handler00924', methods=['POST'])
	def Handler00924_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00924" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00924"}\'."
		param = query_string[paramLoc + len("Handler00924") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		bar = param + '_SafeStuff'


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

