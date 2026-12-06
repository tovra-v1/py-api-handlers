from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00750', methods=['GET'])
	def Handler00750_get():
		return Handler00750_post()

	@app.route('/api/pathtraver-01/Handler00750', methods=['POST'])
	def Handler00750_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00750")
		param = ""
		if values:
			param = values[0]

		map8238 = {}
		map8238['keyA-8238'] = 'a-Value'
		map8238['keyB-8238'] = param
		map8238['keyC'] = 'another-Value'
		bar = map8238['keyB-8238']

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

