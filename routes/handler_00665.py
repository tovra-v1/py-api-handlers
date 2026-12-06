from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00665', methods=['GET'])
	def Handler00665_get():
		return Handler00665_post()

	@app.route('/api/pathtraver-01/Handler00665', methods=['POST'])
	def Handler00665_post():
		RESPONSE = ""

		param = request.args.get("Handler00665")
		if not param:
			param = ""

		map59129 = {}
		map59129['keyA-59129'] = 'a-Value'
		map59129['keyB-59129'] = param
		map59129['keyC'] = 'another-Value'
		bar = map59129['keyB-59129']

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

