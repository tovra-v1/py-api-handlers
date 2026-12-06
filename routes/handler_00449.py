from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00449', methods=['GET'])
	def Handler00449_get():
		return Handler00449_post()

	@app.route('/api/pathtraver-00/Handler00449', methods=['POST'])
	def Handler00449_post():
		RESPONSE = ""

		param = request.headers.get("Handler00449")
		if not param:
		    param = ""

		bar = param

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

