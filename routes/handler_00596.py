from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00596', methods=['GET'])
	def Handler00596_get():
		return Handler00596_post()

	@app.route('/api/redirect-00/Handler00596', methods=['POST'])
	def Handler00596_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00596")
		
		if headers:
			param = headers[0]

		import configparser
		
		bar = 'safe!'
		conf96509 = configparser.ConfigParser()
		conf96509.add_section('section96509')
		conf96509.set('section96509', 'keyA-96509', 'a-Value')
		conf96509.set('section96509', 'keyB-96509', param)
		bar = conf96509.get('section96509', 'keyB-96509')

		import flask

		return flask.redirect(bar)

		return RESPONSE

