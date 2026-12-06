from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00183', methods=['GET'])
	def Handler00183_get():
		return Handler00183_post()

	@app.route('/api/pathtraver-00/Handler00183', methods=['POST'])
	def Handler00183_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00183")
		param = ""
		if values:
			param = values[0]

		map40535 = {}
		map40535['keyA-40535'] = 'a-Value'
		map40535['keyB-40535'] = param
		map40535['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map40535['keyB-40535']
		bar = map40535['keyA-40535']

		import helpers.utils

		fileName = None
		fd = None

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			with open(fileName, 'rb') as fd:
				RESPONSE += (
					f'The beginning of file: \'{escape_for_html(fileName)}\' is:\n\n'
					f'{escape_for_html(fd.read(1000).decode('utf-8'))}'
				)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{{escape_for_html(fileName)}}\': '
				f'{escape_for_html(e.strerror)}'
			)

		return RESPONSE

