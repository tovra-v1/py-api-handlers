from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler01105', methods=['GET'])
	def Handler01105_get():
		return Handler01105_post()

	@app.route('/api/pathtraver-01/Handler01105', methods=['POST'])
	def Handler01105_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01105")

		map12023 = {}
		map12023['keyA-12023'] = 'a-Value'
		map12023['keyB-12023'] = param
		map12023['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map12023['keyB-12023']
		bar = map12023['keyA-12023']

		import helpers.utils

		fileName = None
		fd = None

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'rb')
			RESPONSE += (
				f'The beginning of file: \'{escape_for_html(fileName)}\' is:\n\n'
				f'{escape_for_html(fd.read(1000).decode('utf-8'))}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{{escape_for_html(fileName)}}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

