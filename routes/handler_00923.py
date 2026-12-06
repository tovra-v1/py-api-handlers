from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00923', methods=['GET'])
	def Handler00923_get():
		return Handler00923_post()

	@app.route('/api/xss-00/Handler00923', methods=['POST'])
	def Handler00923_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00923" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00923"}\'."
		param = query_string[paramLoc + len("Handler00923") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		bar = ''
		if param:
			bar = param.split(' ')[0]


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

