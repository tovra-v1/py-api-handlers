from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00417', methods=['GET'])
	def Handler00417_get():
		return Handler00417_post()

	@app.route('/api/redirect-00/Handler00417', methods=['POST'])
	def Handler00417_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00417" in request.form.getlist(name):
				param = name
				break

		import configparser
		
		bar = 'safe!'
		conf87573 = configparser.ConfigParser()
		conf87573.add_section('section87573')
		conf87573.set('section87573', 'keyA-87573', 'a_Value')
		conf87573.set('section87573', 'keyB-87573', param)
		bar = conf87573.get('section87573', 'keyA-87573')

		import flask

		return flask.redirect(bar)

		return RESPONSE

