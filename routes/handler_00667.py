from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00667', methods=['GET'])
	def Handler00667_get():
		return Handler00667_post()

	@app.route('/api/pathtraver-01/Handler00667', methods=['POST'])
	def Handler00667_post():
		RESPONSE = ""

		param = request.args.get("Handler00667")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf88272 = configparser.ConfigParser()
		conf88272.add_section('section88272')
		conf88272.set('section88272', 'keyA-88272', 'a-Value')
		conf88272.set('section88272', 'keyB-88272', param)
		bar = conf88272.get('section88272', 'keyB-88272')

		import helpers.utils

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			with open(fileName, 'wb') as fd:
				RESPONSE += (
					f'Now ready to write to file: {escape_for_html(fileName)}'
				)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)

		return RESPONSE

