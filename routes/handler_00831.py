from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00831', methods=['GET'])
	def Handler00831_get():
		return Handler00831_post()

	@app.route('/api/pathtraver-01/Handler00831', methods=['POST'])
	def Handler00831_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00831")
		if not param:
			param = ""

		map69063 = {}
		map69063['keyA-69063'] = 'a-Value'
		map69063['keyB-69063'] = param
		map69063['keyC'] = 'another-Value'
		bar = map69063['keyB-69063']

		import helpers.utils

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'wb')
			RESPONSE += (
				f'Now ready to write to file: {escape_for_html(fileName)}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

