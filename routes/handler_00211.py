from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00211', methods=['GET'])
	def Handler00211_get():
		return Handler00211_post()

	@app.route('/api/xpathi-00/Handler00211', methods=['POST'])
	def Handler00211_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00211")
		param = ""
		if values:
			param = values[0]

		string37760 = 'help'
		string37760 += param
		string37760 += 'snapes on a plane'
		bar = string37760[4:-17]

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = '/Employees/Employee[@emplid=\'' + bar + '\']'

			nodes = root.xpath(query)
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

