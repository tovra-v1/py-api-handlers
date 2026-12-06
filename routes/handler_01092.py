from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler01092', methods=['GET'])
	def Handler01092_get():
		return Handler01092_post()

	@app.route('/api/trustbound-00/Handler01092', methods=['POST'])
	def Handler01092_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf82558 = configparser.ConfigParser()
		conf82558.add_section('section82558')
		conf82558.set('section82558', 'keyA-82558', 'a-Value')
		conf82558.set('section82558', 'keyB-82558', param)
		bar = conf82558.get('section82558', 'keyB-82558')

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

