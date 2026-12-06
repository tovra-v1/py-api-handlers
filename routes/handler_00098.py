from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00098', methods=['GET'])
	def Handler00098_get():
		return Handler00098_post()

	@app.route('/api/xss-00/Handler00098', methods=['POST'])
	def Handler00098_post():
		RESPONSE = ""

		param = request.form.get("Handler00098")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf43475 = configparser.ConfigParser()
		conf43475.add_section('section43475')
		conf43475.set('section43475', 'keyA-43475', 'a-Value')
		conf43475.set('section43475', 'keyB-43475', param)
		bar = conf43475.get('section43475', 'keyB-43475')


		dict = {}
		dict['bar'] = bar
		dict['otherarg'] = 'this is it'
		RESPONSE += (
			'bar is \'{0[bar]}\' and otherarg is \'{0[otherarg]}\''.format(dict)
		)

		return RESPONSE

