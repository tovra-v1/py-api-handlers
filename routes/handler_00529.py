from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00529', methods=['GET'])
	def Handler00529_get():
		return Handler00529_post()

	@app.route('/api/pathtraver-00/Handler00529', methods=['POST'])
	def Handler00529_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00529")
		
		if headers:
			param = headers[0]

		map5707 = {}
		map5707['keyA-5707'] = 'a-Value'
		map5707['keyB-5707'] = param
		map5707['keyC'] = 'another-Value'
		bar = map5707['keyB-5707']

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

