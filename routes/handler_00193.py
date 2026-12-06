from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00193', methods=['GET'])
	def Handler00193_get():
		return Handler00193_post()

	@app.route('/api/xpathi-00/Handler00193', methods=['POST'])
	def Handler00193_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00193")
		param = ""
		if values:
			param = values[0]

		map73565 = {}
		map73565['keyA-73565'] = 'a-Value'
		map73565['keyB-73565'] = param
		map73565['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map73565['keyB-73565']
		bar = map73565['keyA-73565']

		import elementpath
		import xml.etree.ElementTree as ET
		import helpers.utils

		try:
			root = ET.parse(f'{helpers.utils.RES_DIR}/employees.xml')
			query = f"/Employees/Employee[@emplid=\'{bar}\']"
			nodes = elementpath.select(root, query)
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

