from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00080', methods=['GET'])
	def Handler00080_get():
		response = make_response(render_template('web/deserialization-00/Handler00080.html'))
		response.set_cookie('Handler00080', 'name%3A+safe+data%0Atext%3A+act+like+this+is+conf+data',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00080_post()

	@app.route('/api/deserialization-00/Handler00080', methods=['POST'])
	def Handler00080_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00080", "noCookieValueSupplied"))

		import html
		
		bar = html.escape(param)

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

