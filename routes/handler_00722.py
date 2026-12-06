from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00722', methods=['GET'])
	def Handler00722_get():
		return Handler00722_post()

	@app.route('/api/redirect-00/Handler00722', methods=['POST'])
	def Handler00722_post():
		RESPONSE = ""

		param = request.args.get("Handler00722")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf86126 = configparser.ConfigParser()
		conf86126.add_section('section86126')
		conf86126.set('section86126', 'keyA-86126', 'a_Value')
		conf86126.set('section86126', 'keyB-86126', param)
		bar = conf86126.get('section86126', 'keyA-86126')

		import flask

		return flask.redirect(bar)

		return RESPONSE

