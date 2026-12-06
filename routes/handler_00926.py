from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00926', methods=['GET'])
	def Handler00926_get():
		return Handler00926_post()

	@app.route('/api/xss-00/Handler00926', methods=['POST'])
	def Handler00926_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00926" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00926"}\'."
		param = query_string[paramLoc + len("Handler00926") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		string60830 = ''
		data12 = ''
		copy = string60830
		string60830 = ''
		string60830 += param
		copy += 'SomeOKString'
		bar = copy


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

