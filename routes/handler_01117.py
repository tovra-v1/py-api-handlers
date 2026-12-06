from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-02/Handler01117', methods=['GET'])
	def Handler01117_get():
		return Handler01117_post()

	@app.route('/api/xpathi-02/Handler01117', methods=['POST'])
	def Handler01117_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01117")

		map8971 = {}
		map8971['keyA-8971'] = 'a-Value'
		map8971['keyB-8971'] = param
		map8971['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map8971['keyB-8971']
		bar = map8971['keyA-8971']

		import elementpath
		import xml.etree.ElementTree as ET
		import helpers.utils

		try:
			root = ET.parse(f'{helpers.utils.RES_DIR}/employees.xml')
			nodes = elementpath.select(root, f"/Employees/Employee[@emplid=\'{bar.replace('\'', '&apos;')}\']")
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)


		return RESPONSE

