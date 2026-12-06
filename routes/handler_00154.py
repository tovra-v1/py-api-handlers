from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00154', methods=['GET'])
	def Handler00154_get():
		return Handler00154_post()

	@app.route('/api/trustbound-00/Handler00154', methods=['POST'])
	def Handler00154_post():
		RESPONSE = ""

		param = request.form.get("Handler00154")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf13396 = configparser.ConfigParser()
		conf13396.add_section('section13396')
		conf13396.set('section13396', 'keyA-13396', 'a_Value')
		conf13396.set('section13396', 'keyB-13396', param)
		bar = conf13396.get('section13396', 'keyA-13396')

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

